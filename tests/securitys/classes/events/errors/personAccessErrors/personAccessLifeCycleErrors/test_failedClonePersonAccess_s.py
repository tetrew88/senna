"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedClonePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePersonAccess
    target = PersonAccessTarget()
