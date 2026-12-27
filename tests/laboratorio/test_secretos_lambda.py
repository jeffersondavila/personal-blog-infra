"""Task032: el provider fijado no permite entregar un secreto efimero por environment.

Solo schema y validate en un root sintetico sin backend ni credenciales. Esto no
autoriza planes AWS ni demuestra ausencia de secretos productivos no leidos.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))
from laboratorio import herramientas


class ContratoDeSecretosLambda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tf = os.environ.get("PERSONAL_BLOG_TERRAFORM") or shutil.which("terraform")
        if not cls.tf:
            candidato = herramientas.ruta_de_terraform()
            if candidato.is_file():
                cls.tf = str(candidato)
        if not cls.tf:
            raise unittest.SkipTest("Terraform fijado no disponible; contrato no verificado")
        cls.temporal = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temporal.name)
        for nombre in ("versions.tf", ".terraform.lock.hcl"):
            shutil.copyfile(RAIZ / "terraform" / nombre, cls.root / nombre)
        vacio = cls.root / "aws-config-vacio"
        vacio.write_text("", encoding="utf-8")
        cls.env = {k: v for k, v in os.environ.items() if not k.startswith(("AWS_", "TF_"))}
        cls.env.update(TF_IN_AUTOMATION="1", CHECKPOINT_DISABLE="1", AWS_EC2_METADATA_DISABLED="true",
                       AWS_CONFIG_FILE=str(vacio), AWS_SHARED_CREDENTIALS_FILE=str(vacio))
        args = ["init", "-backend=false", "-input=false", "-lockfile=readonly", "-no-color"]
        if os.environ.get("PERSONAL_BLOG_PLUGIN_DIR"):
            args.append("-plugin-dir=" + os.environ["PERSONAL_BLOG_PLUGIN_DIR"])
        result = cls.ejecutar(args)
        if result.returncode:
            cls.temporal.cleanup()
            raise AssertionError("init offline fallo: " + result.stderr[-1500:])

    @classmethod
    def tearDownClass(cls):
        cls.temporal.cleanup()

    @classmethod
    def ejecutar(cls, args):
        return subprocess.run([cls.tf, *args], cwd=cls.root, env=cls.env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")

    def test_schema_no_ofrece_environment_write_only(self):
        resultado = self.ejecutar(["providers", "schema", "-json"])
        self.assertEqual(resultado.returncode, 0, resultado.stderr[-1500:])
        schemas = json.loads(resultado.stdout)["provider_schemas"][herramientas.PROVIDER]
        bloque = schemas["resource_schemas"]["aws_lambda_function"]["block"]
        variables = bloque["block_types"]["environment"]["block"]["attributes"]["variables"]
        self.assertFalse(variables.get("write_only", False))
        self.assertFalse(any("environment" in nombre and nombre.endswith("_wo")
                             for nombre in bloque["attributes"]))

    def test_environment_ordinario_valida_pero_efimero_se_rechaza(self):
        for efimero in (False, True):
            with self.subTest(efimero=efimero):
                (self.root / "main.tf").write_text('''
variable "secreto_sintetico" {
  type = string
  sensitive = true
  ephemeral = %s
}
resource "aws_lambda_function" "control" {
  function_name = "control-sintetico"
  role = "arn:aws:iam::000000000000:role/control"
  runtime = "python3.12"
  handler = "app.lambda_handler.handler"
  filename = "no-se-lee-en-validate.zip"
  environment {
    variables = { BLOG_DATABASE_URL = var.secreto_sintetico }
  }
}
''' % str(efimero).lower(), encoding="utf-8")
                try:
                    resultado = self.ejecutar(["validate", "-no-color"])
                finally:
                    (self.root / "main.tf").unlink()
                if efimero:
                    self.assertNotEqual(resultado.returncode, 0)
                    self.assertIn("ephemeral", (resultado.stdout + resultado.stderr).lower())
                else:
                    self.assertEqual(resultado.returncode, 0, resultado.stderr[-1500:])
