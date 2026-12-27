"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemSourceNameUpdated
    target = OperatingSystemTarget()
