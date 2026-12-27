"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemTagsUpdated
    target = OperatingSystemTarget()
