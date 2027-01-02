"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedClonePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePerson
    target = PersonTarget()
