"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonLifeCycleError
    target = PersonTarget()
