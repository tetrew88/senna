"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostActivated
    target = HostTarget()
