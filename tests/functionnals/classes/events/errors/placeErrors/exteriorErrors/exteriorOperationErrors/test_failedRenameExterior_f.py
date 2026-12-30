"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedRenameExterior import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRenameExterior_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRenameExterior

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRenameExterior
    target = ExteriorTarget()