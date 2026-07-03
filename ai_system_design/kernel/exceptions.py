class AISystemError(Exception): pass

class ConfigurationError(AISystemError): pass
class SkillError(AISystemError): pass
class TaskError(AISystemError): pass
class StateTransitionError(AISystemError): pass
class ResourceError(AISystemError): pass