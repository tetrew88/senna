"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorFiles import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExteriorFiles_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExteriorFiles

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExteriorFiles
    target = ExteriorTarget()