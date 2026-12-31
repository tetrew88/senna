"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerLifeCycleError
    target = ElementManagerTarget()