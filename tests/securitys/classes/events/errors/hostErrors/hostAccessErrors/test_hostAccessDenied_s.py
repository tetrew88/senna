"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostAccessDenied
    target = HostTarget()
