"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.personAccessLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessLifeCycleError
    target = PersonAccessTarget()
