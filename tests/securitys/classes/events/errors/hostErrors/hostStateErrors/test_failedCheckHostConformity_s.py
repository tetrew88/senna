"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedCheckHostConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHostConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHostConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHostConformity
    target = HostTarget()
