"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostAccessDenied
    target = HostTarget()
