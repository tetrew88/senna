"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.personAccessLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessLifeCycleError
    target = PersonAccessTarget()
