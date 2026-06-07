class ProjectNotFoundError(Exception):
    pass


class BatchNotFoundError(Exception):
    pass


class PaperNotFoundError(Exception):
    pass


class AnalysisNotFoundError(Exception):
    pass


class ComparisonNotFoundError(Exception):
    pass


class GapNotFoundError(Exception):
    pass


class DuplicateProjectError(Exception):
    pass


class DuplicatePaperError(Exception):
    pass


class InvalidFileTypeError(Exception):
    pass


class InsufficientPapersError(Exception):
    pass


class InvalidWorkflowError(Exception):
    pass

class DuplicateBatchError(Exception):
    pass
class EmptyPDFError(Exception):
    pass
class DuplicateAnalysisError(Exception):
    pass