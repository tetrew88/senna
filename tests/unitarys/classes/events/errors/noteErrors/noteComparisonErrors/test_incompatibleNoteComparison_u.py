"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteComparisonErrors.incompatibleNoteComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleNoteComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleNoteComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleNoteComparison
    target = NoteTarget()
    mothers = (NoteComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "noteComparisonError",
        "event": "incompatible note comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible note comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible note comparison error"
    }
