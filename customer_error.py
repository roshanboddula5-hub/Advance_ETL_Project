class ExtractionError(Exception):
    pass

class TransformationError(Exception):
    pass

class LoadingError(Exception):
    pass

# try:
#     raise Extractionerror("sourdce data unavilable")

# except Exception as error:
#     print("error",error)