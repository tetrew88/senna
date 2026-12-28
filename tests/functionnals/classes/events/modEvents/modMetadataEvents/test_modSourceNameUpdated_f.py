"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_modSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModSourceNameUpdated
    target = ModTarget()
