"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonLifeCycleError
    target = PersonTarget()
