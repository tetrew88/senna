"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerLifeCycleError
    target = ElementManagerTarget()