"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonExpiredError
    target = PersonTarget()
