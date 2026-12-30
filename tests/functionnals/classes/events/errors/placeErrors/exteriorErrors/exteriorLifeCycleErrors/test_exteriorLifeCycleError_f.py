"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_exteriorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExteriorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExteriorLifeCycleError
    target = ExteriorTarget()