"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemExtraDataUpdated
    target = OperatingSystemTarget()
