"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostDescriptionUpdated
    target = HostTarget()
