"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentIdentityUpdated
    target = SystemComponentTarget()
