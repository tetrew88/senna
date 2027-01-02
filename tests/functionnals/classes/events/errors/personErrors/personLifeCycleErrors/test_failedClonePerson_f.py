"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedClonePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedClonePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedClonePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedClonePerson
    target = PersonTarget()
