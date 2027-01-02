"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedCreatePerson import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePerson_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePerson

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePerson
    target = PersonTarget()
