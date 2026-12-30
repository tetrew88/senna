"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedRenameExterior import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameExterior_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameExterior

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameExterior
    target = ExteriorTarget()