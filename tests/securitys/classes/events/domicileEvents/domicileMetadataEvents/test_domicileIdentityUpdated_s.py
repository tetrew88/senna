"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileMetadataEvents.domicileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileIdentityUpdated
    target = DomicileTarget()