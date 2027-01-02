"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePerson
    target = PersonTarget()
