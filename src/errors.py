class ConfigError(Exception):
    pass
class ConfigSyntaxError(ConfigError):
    pass
class ConfigSemanticError(ConfigError):
    pass