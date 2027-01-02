"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.personExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonExpiredError
    target = PersonTarget()
