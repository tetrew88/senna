"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.failedCheckHostConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHostConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHostConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHostConformity
    target = HostTarget()
