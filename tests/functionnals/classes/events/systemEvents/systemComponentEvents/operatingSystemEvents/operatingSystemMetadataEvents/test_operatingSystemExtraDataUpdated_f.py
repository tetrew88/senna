"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemExtraDataUpdated
    target = OperatingSystemTarget()
