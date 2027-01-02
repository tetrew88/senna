"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedInitializePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePerson
    target = PersonTarget()
