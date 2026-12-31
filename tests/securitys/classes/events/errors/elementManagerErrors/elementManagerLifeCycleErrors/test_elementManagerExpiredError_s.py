"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerExpiredError
    target = ElementManagerTarget()