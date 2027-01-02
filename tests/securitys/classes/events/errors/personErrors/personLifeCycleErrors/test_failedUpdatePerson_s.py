"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePerson
    target = PersonTarget()
