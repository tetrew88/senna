"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.exteriorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorOperationError
    target = ExteriorTarget()