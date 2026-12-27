"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostUnreachable
    target = HostTarget()