"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostMetadataEvent
    target = HostTarget()
