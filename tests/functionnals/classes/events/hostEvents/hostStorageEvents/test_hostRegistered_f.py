"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStorageEvents.hostRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostRegistered
    target = HostTarget()
