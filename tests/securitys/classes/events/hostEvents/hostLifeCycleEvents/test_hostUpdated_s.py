"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostUpdated
    target = HostTarget()
