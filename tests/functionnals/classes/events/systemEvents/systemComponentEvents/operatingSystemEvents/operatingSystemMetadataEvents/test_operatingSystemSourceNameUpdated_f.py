"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemSourceNameUpdated
    target = OperatingSystemTarget()
