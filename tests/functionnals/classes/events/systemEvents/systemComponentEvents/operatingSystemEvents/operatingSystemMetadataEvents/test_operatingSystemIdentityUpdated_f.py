"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemIdentityUpdated
    target = OperatingSystemTarget()
