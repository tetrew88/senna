"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostUnregistered
    target = HostTarget()
