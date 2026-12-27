"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemDescriptionUpdated
    target = OperatingSystemTarget()
