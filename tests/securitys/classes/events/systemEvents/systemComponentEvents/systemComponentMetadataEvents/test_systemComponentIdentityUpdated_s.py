"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentIdentityUpdated
    target = SystemComponentTarget()
