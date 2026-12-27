"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemIdentityUpdated
    target = OperatingSystemTarget()
