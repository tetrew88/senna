"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostUnreachable
    target = HostTarget()