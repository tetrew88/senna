"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostDescriptionUpdated
    target = HostTarget()
