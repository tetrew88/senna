"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemDescriptionUpdated
    target = OperatingSystemTarget()
