"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostLifeCycleError
    target = HostTarget()
