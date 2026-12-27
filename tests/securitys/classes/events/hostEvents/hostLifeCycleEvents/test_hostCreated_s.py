"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostCreated
    target = HostTarget()
