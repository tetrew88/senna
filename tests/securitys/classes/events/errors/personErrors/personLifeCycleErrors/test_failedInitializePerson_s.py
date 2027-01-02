"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedInitializePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePerson
    target = PersonTarget()
