"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.failedChangeExteriorFiles import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExteriorFiles_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExteriorFiles

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExteriorFiles
    target = ExteriorTarget()