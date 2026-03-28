from jsonschema import ValidationError, validate
import json

class ValidaJson:
    def __init__(self, path_json, path_schema):
        self.arquivo_json = self.consulta_arquivo_json(path_json)
        self.schema = self.consulta_arquivo_json(path_schema)

    def valida_dados(self):
        try:
            for dado in self.arquivo_json:
                validate(instance=dado, schema=self.schema)
            
            print("Validação bem-sucedida.")
            return True
        except ValidationError as e:
            print(f"Erro de validação: {e.message}")
            return False
        except Exception as e:
            print(f"Erro genérico: {e}")
            return False

    def consulta_arquivo_json(self, path_json):
        return json.load(open(path_json, "r"))


if __name__ == "__main__":    
    validador =  ValidaJson("pokemon.json", "json_schema.json")

    validador.valida_dados()
