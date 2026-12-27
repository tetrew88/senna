"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostTagsEvents.hostTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostTagsUpdated
    target = HostTarget()
