import unittest

from scripts.verificar_texto import analisar_texto


SECOES = ["RESUMO", "EXPERIÊNCIA PROFISSIONAL", "IDIOMAS"]


class VerificarTextoTest(unittest.TestCase):
    def test_texto_limpo_nao_tem_problemas(self):
        texto = (
            "PESSOA TESTE\nRESUMO\nExperiência em Java.\n"
            "EXPERIÊNCIA PROFISSIONAL\nAtuação profissional.\nIDIOMAS\nPortuguês."
        )
        resultado = analisar_texto(texto, SECOES)
        self.assertTrue(resultado["ok"])
        self.assertEqual(resultado["problemas"], [])

    def test_secao_ausente_e_erro(self):
        texto = "RESUMO\nTexto.\nEXPERIÊNCIA PROFISSIONAL\nTexto."
        resultado = analisar_texto(texto, SECOES)
        self.assertFalse(resultado["ok"])
        self.assertTrue(
            any(
                p["tipo"] == "secao_ausente" and p["detalhe"] == "IDIOMAS"
                for p in resultado["problemas"]
            )
        )

    def test_secao_com_letras_espacadas_e_fragmentada(self):
        texto = (
            "R E S U M O\nTexto.\nEXPERIÊNCIA PROFISSIONAL\nTexto.\nIDIOMAS\nPortuguês."
        )
        resultado = analisar_texto(texto, SECOES)
        self.assertFalse(resultado["ok"])
        self.assertTrue(
            any(
                p["tipo"] == "secao_fragmentada" and p["detalhe"] == "RESUMO"
                for p in resultado["problemas"]
            )
        )
        self.assertFalse(
            any(
                p["tipo"] == "secao_ausente" and p["detalhe"] == "RESUMO"
                for p in resultado["problemas"]
            )
        )

    def test_ligaduras_suspeitas_sao_avisadas(self):
        texto = (
            "RESUMO\nAdmitida e marketing.\nEXPERIÊNCIA PROFISSIONAL\n"
            "Atuação profissional.\nIDIOMAS\nPortuguês."
        ).replace("Admitida", "Admi4da").replace("marketing", "marke]ng")
        resultado = analisar_texto(texto, SECOES)
        tokens = [
            p["detalhe"]
            for p in resultado["problemas"]
            if p["tipo"] == "token_suspeito"
        ]
        self.assertIn("Admi4da", tokens)
        self.assertIn("marke]ng", tokens)

    def test_caractere_de_substituicao_e_erro(self):
        texto = "RESUMO\nExperi�ncia.\nEXPERIÊNCIA PROFISSIONAL\nTexto.\nIDIOMAS\nPortuguês."
        resultado = analisar_texto(texto, SECOES)
        self.assertFalse(resultado["ok"])
        self.assertTrue(any(p["tipo"] == "caractere_invalido" for p in resultado["problemas"]))

    def test_texto_vazio_e_erro(self):
        resultado = analisar_texto("  \n ", SECOES)
        self.assertFalse(resultado["ok"])
        self.assertTrue(any(p["tipo"] == "texto_vazio" for p in resultado["problemas"]))


if __name__ == "__main__":
    unittest.main()
