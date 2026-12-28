"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModSourceNameUpdated
    target = ModTarget()
