"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentDescriptionUpdated
    target = SystemComponentTarget()
