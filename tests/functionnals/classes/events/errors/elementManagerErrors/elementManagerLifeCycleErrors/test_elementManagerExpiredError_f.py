"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerExpiredError
    target = ElementManagerTarget()