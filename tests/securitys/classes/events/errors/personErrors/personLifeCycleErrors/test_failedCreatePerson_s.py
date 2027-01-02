"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedCreatePerson import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePerson_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePerson

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePerson
    target = PersonTarget()
