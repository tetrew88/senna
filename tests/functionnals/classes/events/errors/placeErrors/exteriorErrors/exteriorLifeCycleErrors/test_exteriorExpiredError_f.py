"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorExpiredError
    target = ExteriorTarget()