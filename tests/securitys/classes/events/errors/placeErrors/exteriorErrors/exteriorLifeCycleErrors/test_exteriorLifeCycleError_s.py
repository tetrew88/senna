"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_exteriorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExteriorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExteriorLifeCycleError
    target = ExteriorTarget()