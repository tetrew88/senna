"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedClonePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedClonePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedClonePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedClonePersonAccess
    target = PersonAccessTarget()
