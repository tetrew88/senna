"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostModificationDenied
    target = HostTarget()
