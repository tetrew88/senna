"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorExpiredError
    target = ExteriorTarget()