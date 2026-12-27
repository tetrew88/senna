"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemIdentityUpdated
    target = SystemTarget()
